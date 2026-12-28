import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Language(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    python: _ClassVar[Language]
    java: _ClassVar[Language]
    c: _ClassVar[Language]
    cpp: _ClassVar[Language]
    js: _ClassVar[Language]

class GraderFeedback(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TimeLimitExceeded: _ClassVar[GraderFeedback]
    MemoryLimitExceeded: _ClassVar[GraderFeedback]
    WrongAnswer: _ClassVar[GraderFeedback]
    RuntimeError: _ClassVar[GraderFeedback]
    Nice: _ClassVar[GraderFeedback]
python: Language
java: Language
c: Language
cpp: Language
js: Language
TimeLimitExceeded: GraderFeedback
MemoryLimitExceeded: GraderFeedback
WrongAnswer: GraderFeedback
RuntimeError: GraderFeedback
Nice: GraderFeedback

class GraderRequest(_message.Message):
    __slots__ = ("source_code", "language", "expected_stdout")
    SOURCE_CODE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_STDOUT_FIELD_NUMBER: _ClassVar[int]
    source_code: str
    language: Language
    expected_stdout: str
    def __init__(self, source_code: _Optional[str] = ..., language: _Optional[_Union[Language, str]] = ..., expected_stdout: _Optional[str] = ...) -> None: ...

class GraderResponse(_message.Message):
    __slots__ = ("req_id", "acknowledgement", "grader_result", "created_at")
    REQ_ID_FIELD_NUMBER: _ClassVar[int]
    ACKNOWLEDGEMENT_FIELD_NUMBER: _ClassVar[int]
    GRADER_RESULT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    req_id: int
    acknowledgement: GraderAcknowledgement
    grader_result: GraderResult
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, req_id: _Optional[int] = ..., acknowledgement: _Optional[_Union[GraderAcknowledgement, _Mapping]] = ..., grader_result: _Optional[_Union[GraderResult, _Mapping]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GraderAcknowledgement(_message.Message):
    __slots__ = ("ok",)
    OK_FIELD_NUMBER: _ClassVar[int]
    ok: bool
    def __init__(self, ok: _Optional[bool] = ...) -> None: ...

class GraderResult(_message.Message):
    __slots__ = ("accepted", "feedback", "grader_comment", "completed_at")
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    GRADER_COMMENT_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    accepted: bool
    feedback: _containers.RepeatedScalarFieldContainer[GraderFeedback]
    grader_comment: str
    completed_at: _timestamp_pb2.Timestamp
    def __init__(self, accepted: _Optional[bool] = ..., feedback: _Optional[_Iterable[_Union[GraderFeedback, str]]] = ..., grader_comment: _Optional[str] = ..., completed_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
