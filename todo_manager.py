import requests

BASE_URL = "https://jsonplaceholder.typicode.com/todos"

def get_todos(limit=5):
    r = requests.get(BASE_URL, timeout=15)
    r.raise_for_status()
    return r.json()[:limit]

def get_todo(todo_id):
    r = requests.get(f"{BASE_URL}/{todo_id}", timeout=15)
    r.raise_for_status()
    return r.json()

def create_todo(title, user_id=1):
    payload = {"title": title, "completed": False, "userId": user_id}
    r = requests.post(BASE_URL, json=payload, timeout=15)
    r.raise_for_status()
    return r.json()

def update_todo(todo_id, new_title, completed=True):
    payload = {"id": todo_id, "title": new_title, "completed": completed, "userId": 1}
    r = requests.put(f"{BASE_URL}/{todo_id}", json=payload, timeout=15)
    r.raise_for_status()
    return r.json()

def delete_todo(todo_id):
    r = requests.delete(f"{BASE_URL}/{todo_id}", timeout=15)
    return r.status_code

def menu():
    while True:
        print("\n=== TODO Manager (REST) ===")
        print("1) List todos")
        print("2) Get todo by ID")
        print("3) Create todo")
        print("4) Update todo")
        print("5) Delete todo")
        print("0) Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                n = int(input("How many to list? "))
                print(get_todos(n))
            elif choice == "2":
                tid = int(input("Todo ID: "))
                print(get_todo(tid))
            elif choice == "3":
                title = input("Title: ")
                uid = int(input("User ID (default 1): ") or "1")
                print(create_todo(title, uid))
            elif choice == "4":
                tid = int(input("Todo ID to update: "))
                title = input("New title: ")
                completed = input("Completed? (y/n): ").lower().startswith("y")
                print(update_todo(tid, title, completed))
            elif choice == "5":
                tid = int(input("Todo ID to delete: "))
                print("Status:", delete_todo(tid))
            elif choice == "0":
                break
            else:
                print("Invalid choice")
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    menu()
