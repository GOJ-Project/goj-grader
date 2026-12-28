from dataclasses import dataclass

import docker
from requests import ReadTimeout

MASTER_TIMEOUT = 10.0


@dataclass
class DockerRunResult:
    stdout: str
    stderr: str
    status: int
    timeout: bool


class DockerService:
    client: docker.DockerClient

    def __init__(self) -> None:
        self.client = docker.from_env()

    def run_program(self) -> DockerRunResult:
        container = self.client.containers.create(
            "goj-runner:1.0", command=['echo "Hello, World!"']
        )

        container.start()

        timeout = False
        result = None
        try:
            result = container.wait(timeout=MASTER_TIMEOUT)
        except ReadTimeout:
            timeout = True

        stdout = container.logs(stderr=False).decode("utf-8")
        stderr = container.logs(stdout=False).decode("utf-8")
        status = result["StatusCode"] if result else -100

        runResult = DockerRunResult(stdout, stderr, status, timeout)

        return runResult
