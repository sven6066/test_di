import sqlite3
from abc import ABC, abstractmethod
from dependency_injector import containers, providers


class DatabaseInterface(ABC):
    @abstractmethod
    def execute_query(self, query:str) -> list[str]:
        pass

class UserRepositoryInterface(ABC):
    @abstractmethod
    def get_users(self) -> list[str]:
        pass

class ProductionDatabase(DatabaseInterface):
    def __init__(self):
        print("СУПЕР КОНЕКТИНГ")

    def execute_query(self, query:str) -> list[str]:
        print(f"ОЧЕРЁДКА {query}")
        return ["result1", "result2"]

class SQLUserRepository(UserRepositoryInterface):
    def __init__(self, database:DatabaseInterface):
        self.database = database

    def get_users(self):
        return self.database.execute_query("SELECT * FROM users")

# class DatabaseConnection:
#     def __init__(self):
#         print("конектинг дата база")
#
#     def execute_query(self, query):
#         print(f"очередь ништяков {query}")
#         return ["result1", "result2"]

# class UserRepository:
#     def __init__(self, database):
#         self.database = database
#
#     def get_users(self):
#         return self.database.execute_query("SELECT * FROM users")

class UserService:
    def __init__(self, user_repository:UserRepositoryInterface):
        self.repository = user_repository

    def get_all_users(self):
        return self.repository.get_users()

class Container (containers.DeclarativeContainer):
    database = providers.Singleton(ProductionDatabase)
    user_repository = providers.Singleton(SQLUserRepository, database=database)
    user_service = providers.Singleton(UserService, user_repository=user_repository)

def create_user_service() -> UserService:
    database = ProductionDatabase()
    repository = SQLUserRepository(database)
    service = UserService(repository)
    return service

if __name__ == "__main__":
    container = Container()
    user_service = container.user_service()
    users = user_service.get_all_users()
    print(f"Retrieved users: {users}")


# if __name__ == "__main__":
#     user_service = create_user_service()
#     users = user_service.get_all_users()
#     print(f"Retrieved users: {users}")


# if __name__ == "__main__":
#     database = DatabaseConnection()
#     user_repository = UserRepository(database)
#     user_service = UserService(user_repository)
#     users = user_service.get_all_users()
#     print(f"Retrieved users: {users}")

#
# class MockDatabaseConnection:
#     def __init__(self):
#         print("создание МОКАЧИНО")
#
#     def execute_query(self, query):
#         print(f"супер очередь {query}")
#         return ['mock_user1', 'mock_user2']
#
# if __name__ == "__main__":
#     database = MockDatabaseConnection()
#     user_repository = UserRepository(database)
#     user_service = UserService(user_repository)
#     users = user_service.get_all_users()
#     print(f"Retrieved users: {users}")








