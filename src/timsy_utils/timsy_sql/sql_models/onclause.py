# TODO: Import add_square_bracket and add_square_brackets when they are properly defined
def add_square_bracket(value):
    """Placeholder function - TODO: implement or import from correct module"""
    return f"[{value}]" if value else None


def add_square_brackets(values):
    """Placeholder function - TODO: implement or import from correct module"""
    return [add_square_bracket(v) for v in values] if values else []


class OnClause:
    def __init__(self, schema: str | None, table: str, column: str, columns: list = None, alias: str = None):
        self.schema = schema if schema else 'dbo'
        self.table = table
        self.column = add_square_bracket(column)
        self.columns = add_square_brackets(columns)
        self.alias = add_square_bracket(alias)
        self.has_on_join_multiple_columns = len(self.columns) > 1

    def join_to(self) -> str:
        if self.alias:
            return f'{self.schema}.{self.table} AS {self.alias}'
        return f'{self.schema}.{self.table}'

    @classmethod
    def from_dict(cls, table: dict):
        return cls(table.get('schema', 'dbo'), table['table'], table['column'], table.get('alias', None))

