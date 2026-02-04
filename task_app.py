import pymysql
import sys
from datetime import datetime

STATUS_MAP = {
    "1": "未着手",
    "2": "進行中",
    "3": "完了"
}

def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='pyapp',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

def add_task():
    name = input("タスク名： ")
    description = input("内容： ")
    staff = input("担当者： ")
    deadline = input("期限 (YYYY-MM-DD)： ")
    
    try:
        datetime.strptime(deadline, '%Y-%m-%d')
    except ValueError:
        print("[エラー] 期限は YYYY-MM-DD 形式で入力してください。")
        return
    
    with get_connection() as conn:
        with conn.cursor() as cursor:
            sql = "INSERT INTO tasks (name, description, staff, deadline, status) VALUES (%s, %s, %s, %s, '未着手')"
            cursor.execute(sql, (name, description, staff, deadline))
        conn.commit()

    print("タスクを登録しました。")

def list_tasks():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM tasks")
            for row in cursor.fetchall():
                print(
                    f"ID:{row['id']} | {row['name']} "
                    f"[{row['status']}] 期限:{row['deadline']} 担当:{row['staff']}"
                )

def update_task():
    task_id = input("更新するタスクID： ")

    if not task_id.isdigit():
        print("タスクIDは数字で入力してください。")
        return

    print("ステータスを選択してください：")
    for k, v in STATUS_MAP.items():
        print(f"{k}: {v}")

    choice = input("選択 (1/2/3) > ")
    new_status = STATUS_MAP.get(choice)

    if not new_status:
        print("1〜3の番号で選択してください。処理を中断します。")
        return

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE tasks SET status=%s WHERE id=%s",
                (new_status, task_id)
            )
        conn.commit()

    print(f"タスクのステータスを「{new_status}」に更新しました。")

def delete_task():
    task_id = input("削除するタスクID: ")
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM tasks WHERE id=%s", (task_id))
        conn.commit()

    print("タスクを削除しました。")

def main():
    if len(sys.argv) != 2:
        print("使用法: python task_app.py [add/list/update/delete]")
        return

    arg = sys.argv[1]

    if arg == "add": add_task()
    elif arg == "list": list_tasks()
    elif arg == "update": update_task()
    elif arg == "delete": delete_task()

if __name__ == "__main__":
    main()