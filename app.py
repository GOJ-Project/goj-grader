from concurrent import futures
from queue import Queue


import grpc

from docker_service import DockerService
from protos.generated import grader_pb2_grpc

from grader_servicer import GOJGrader, WorkQueueTask
from worker import SimulatedWorker, Worker, DockerWorker


class App:
    work_queue: Queue[WorkQueueTask]

    docker_service: DockerService
    grader: GOJGrader
    worker: Worker

    def __init__(self):
        self.work_queue = Queue(maxsize=100)
        self.docker_service = DockerService()
        self.grader = GOJGrader(self.work_queue)
        self.worker = DockerWorker(self.work_queue, self.docker_service)

    def run(self):
        print("Starting GOJ Grader")
        self.worker.start()

        server = grpc.server(futures.ThreadPoolExecutor(max_workers=30))
        grader_pb2_grpc.add_GOJGraderServicer_to_server(self.grader, server)

        server.add_insecure_port("[::]:50051")

        server.start()

        server.wait_for_termination()
