from abc import abstractmethod
from datetime import datetime
from queue import Queue
import threading
import time

from docker_service import DockerRunResult, DockerService
from protos.generated.grader_pb2 import GraderFeedback, GraderRequest, GraderResult
from grader_servicer import WorkQueueTask


def record_fault(grader_result: GraderResult, fault) -> None:
    grader_result.accepted = False
    grader_result.feedback.append(fault)


class Worker:
    thread: threading.Thread
    work_queue: Queue[WorkQueueTask]

    def __init__(self, work_queue: Queue[WorkQueueTask]):
        self.thread = threading.Thread(target=self._worker, daemon=True)
        self.work_queue = work_queue

    @abstractmethod
    def _worker(self):
        pass

    def start(self):
        self.thread.start()


class DockerWorker(Worker):
    docker_service: DockerService

    def __init__(self, work_queue: Queue[WorkQueueTask], docker_service: DockerService):
        self.docker_service = docker_service
        super().__init__(work_queue)

    # TODO: move this out of the class
    def _grade_result(
        self, docker_result: DockerRunResult, grader_request: GraderRequest
    ) -> GraderResult:
        grader_result = GraderResult()

        grader_result.completed_at.FromDatetime(datetime.now())
        grader_result.grader_comment = "Graded!"

        grader_result.accepted = True

        if docker_result.timeout:
            record_fault(grader_result, GraderFeedback.TimeLimitExceeded)

        # Status Code check
        if docker_result.status != 0:
            record_fault(grader_result, GraderFeedback.RuntimeError)

        if docker_result.status == 69:
            record_fault(grader_result, GraderFeedback.Nice)

        # Matching Stdout
        if docker_result.stdout.strip() != grader_request.expected_stdout.strip():
            record_fault(grader_result, GraderFeedback.WrongAnswer)

        return grader_result

    def _worker(self):
        while True:
            task = self.work_queue.get()

            if task.cancelled:
                continue

            result = self.docker_service.run_program()

            grader_result = self._grade_result(result, task.grader_request)

            if not task.cancelled:
                task.grader_result = grader_result
                task.event.set()


class SimulatedWorker(Worker):
    def _worker(self):
        while True:
            task = self.work_queue.get()
            time.sleep(3)

            if not task.cancelled:
                task.grader_result = GraderResult(
                    accepted=True,
                    feedback=None,
                    grader_comment="Simulated Worker",
                    completed_at=datetime.now(),
                )
                task.event.set()
