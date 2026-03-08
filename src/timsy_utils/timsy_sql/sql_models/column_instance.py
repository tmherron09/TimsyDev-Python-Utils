from dataclasses import dataclass


@dataclass
class ColumnInstance:
    alias: str
    table: str
    sql_column_type: str  # SQLColumnType - TODO: import when type is defined
    is_nullable: bool
    condition: str | None
    description: str
