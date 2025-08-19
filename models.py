class Todo:
    _id = 1

    def __init__(self, title, description, completed=False):
        self.id = Todo._id
        self.title = title
        self.description = description
        self.completed = completed
        Todo._id += 1
