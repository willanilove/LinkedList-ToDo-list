# You'll need to include your LinkedList and Node classes from the lesson

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

# Adds a new node to the end of the list:
    def append(self, item):
        node = Node(item)
        if self.head == None:
            self.head = node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = node
            
# ------END OF LESSON------

    def get_at_position(self, index):
        current = self.head
        position = 0
        while current is not None:
            if position == index:
                return current.data
            current = current.next
            position += 1
        return None

    def delete_at_position(self, index):
        if index < 0:
            return False
        
        if index == 0:
            if self.head is not None:
                self.head = self.head.next
                return True
            else:
                return False
            
        current = self.head
        position = 0
        
        while current is not None and position < index - 1:
            current = current.next
            position += 1
            
        if current is not None and current.next is not None:
            current.next = current.next.next
            return True
        return False

    def traverse(self):
        items = []
        current = self.head
        while current is not None:
            items.append(current.data)
            current = current.next
        return items

# Used to create a task with a name & a status (complete/incomplete):
class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"

    def __str__(self):
        return f"{self.name} - {self.complete.capitalize()}"

# ---------STARTER CODE---------
class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()      # Use your LinkedList to store Task objects

# IMPLEMENT THESE METHODS:
    def add_task(self, task_name):
        new_task = Task(task_name)
        self.tasks.append(new_task)
        print(f"Added: {task_name}")

    def complete_task(self, position):

        index = position - 1
        task = self.tasks.get_at_position(index)
        if task is not None:
            task.complete = "complete"
            return True
        return False

    def remove_task(self, position):
        index = position - 1
        success = self.tasks.delete_at_position(index)
        return success

    def view_all_tasks(self):
        
        print(self.list_name)
        print("=" * len(self.list_name))
        all_tasks = self.tasks.traverse()
        number = 1
        for task in all_tasks:
            print(f"{number}. {task}")
            number += 1

# ---------TESTING IMPLEMENTATION---------

def test_todo_list():
    """Test function to verify ToDoList functionality"""
    print("=== Testing To-Do List Implementation ===\n")

    # Create a new to-do list
    todo = ToDoList("School Tasks")

    # Test adding tasks
    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")

    # Test viewing all tasks
    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()

    # Test completing tasks
    print("\n3. Completing some tasks...")
    todo.complete_task(2)  # Complete second task
    todo.complete_task(4)  # Complete fourth task

    # Test viewing after completion
    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()

    # Test removing tasks
    print("\n5. Removing a task...")
    todo.remove_task(3)  # Remove third task
    todo.view_all_tasks()

    # Test edge cases
    print("\n6. Testing edge cases...")
    print("Trying to complete task at invalid position:")
    result = todo.complete_task(10)  # Position that doesn't exist
    print(f"Result: {result}")

    print("Trying to remove task at invalid position:")
    result = todo.remove_task(0)  # Invalid position (should be 1-indexed)
    print(f"Result: {result}")

    print("\n=== Test completed! ===")

test_todo_list()