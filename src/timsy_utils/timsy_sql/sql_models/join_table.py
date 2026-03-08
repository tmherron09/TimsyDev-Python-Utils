from timsy_utils.timsy_sql.sql_models.join_types import JoinType
from timsy_utils.timsy_sql.sql_models.onclause import OnClause
from timsy_utils.timsy_sql.sql_models.table_relationship import TableRelationship


class JoinTable:
    def __init__(self, join_type: JoinType, on_source: OnClause,
                 on_target: OnClause):
        self.join_type = join_type
        self.on_source = on_source
        self.on_target = on_target

    @classmethod
    def from_direct(cls, join_type: JoinType, source_schema: str | None, source_table: str, source_column: str,
                    target_schema: str | None, target_table: str, target_column: str, source_alias: str = None,
                    target_alias: str = None):
        on_source = OnClause(source_schema, source_table, source_column, source_alias)
        on_target = OnClause(target_schema, target_table, target_column, target_alias)
        return cls(join_type, on_source, on_target)

    @classmethod
    def from_table_relationship(cls, join_type: JoinType, table_relationship: TableRelationship):  # TableRelationship - TODO: import when type is defined
        return cls(join_type, OnClause.from_dict(table_relationship.table_a), OnClause.from_dict(table_relationship.table_b))

    def format_from(self, schema: str, table: str, alias: str = None) -> str:
        if alias:
            return f'FROM {schema}.{table} AS {alias}'
        return f'FROM {schema}.{table}'

    def format_join(self) -> str:
        return f'\n\t{self.join_type} {self.on_target.join_to()}\n\t\tON {self.on_source.column} = {self.on_target.column}'
