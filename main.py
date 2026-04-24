import random

class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.completed = random.choice([True, False])

    def mark_done(self):
        self.completed = True

    def show_info(self):
        status = "Выполнено" if self.completed else "Не выполнено"
        print(f"Задача: {self.title}")
        print(f"Описание: {self.description}")
        print(f"Дедлайн: {self.deadline}")
        print(f"Статус: {status}")
        print("-----")


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)
                print("Задача удалена")
                return
        print("Задача не найдена")

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_done()
                print("Задача выполнена")
                return
        print("Задача не найдена")

    def show_tasks(self):
        if len(self.tasks) == 0:
            print("Список задач пуст")
        else:
            for task in self.tasks:
                task.show_info()


manager = TaskManager()

t1 = Task("Уроки", "Сделать домашку по математике", "25.04")
t2 = Task("Зал", "Потренироваться (грудь/ноги)", "26.04")
t3 = Task("Прогулка", "Погулять с друзьями", "27.04")

manager.add_task(t1)
manager.add_task(t2)
manager.add_task(t3)

manager.show_tasks()