from dataclasses import dataclass


@dataclass
class Proc:
    name: str
    parameters: str  # TODO: Create Parameter Class.
    server: str
    database_location: str  # TODO: Create Database Class.
    database_refs: list[str]
    table_list: list[str]  # TODO Create Table Class.
