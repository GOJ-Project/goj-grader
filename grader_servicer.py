from dataclasses import dataclass
from datetime import datetime
from queue import Queue
from random import randrange
import threading

import grpc

from protos.generated.grader_pb2 import (
    GraderAcknowledgement,
    GraderRequest,
    GraderResponse,
    GraderResult,
)
from protos.generated import grader_pb2_grpc


@dataclass
class WorkQueueTask:
    grader_request: GraderRequest
    event: threading.Event
    cancelled: bool
    grader_result: GraderResult | None


class GOJGrader(grader_pb2_grpc.GOJGraderServicer):
    work_queue: Queue[WorkQueueTask]

    def __init__(self, work_queue):
        self.work_queue = work_queue

    def GradeRequest(self, request: GraderRequest, context: grpc.ServicerContext):
        created_at = datetime.now()
        req_id = randrange(0, 10_000_000)

        task = WorkQueueTask(
            grader_request=request,
            event=threading.Event(),
            cancelled=False,
            grader_result=None,
        )

        self.work_queue.put(task)

        yield GraderResponse(
            req_id=req_id,
            acknowledgement=GraderAcknowledgement(ok=True),
            created_at=created_at,
        )

        print(f"Grader Request Received (id={req_id})")

        while context.is_active():
            if task.event.wait(timeout=1.0):
                print("Event received")
                break

        # The task got cancelled
        if not task.event.is_set():
            task.cancelled = True
            print("Cancelled existing task")

            # Client already aborted. Just early return.
            return

        if task.grader_result is None:
            print("Grader did not set feedback. This is a bug")

            context.abort(grpc.StatusCode.INTERNAL, "Failed to obtain grader feedback")
            return

        yield GraderResponse(
            req_id=req_id, created_at=created_at, grader_result=task.grader_result
        )
