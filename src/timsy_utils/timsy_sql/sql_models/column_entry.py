from dataclasses import dataclass


@dataclass
class ColumnEntry:
    name: str
    sql_column_type: str  # SQLColumnType - TODO: import when type is defined
    column_instance: list  # List[ColumnInstance] - TODO: add type when implemented
    procs_using: list  # List[Proc] - TODO: add type when implemented
