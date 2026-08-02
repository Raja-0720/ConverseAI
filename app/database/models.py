from .db import cursor, conn


def save_message(session_id, role, message):
    cursor.execute(
        """
        INSERT INTO chats(session_id,role,message)
        VALUES(?,?,?)
        """,
        (session_id, role, message),
    )

    conn.commit()


def get_chat(session_id):
    cursor.execute(
        """
        SELECT role,message
        FROM chats
        WHERE session_id=?
        ORDER BY id
        """,
        (session_id,),
    )

    return cursor.fetchall()


def get_sessions():
    cursor.execute("""
    SELECT
        session_id,
        MIN(id)
    FROM chats
    WHERE role='user'
    GROUP BY session_id
    ORDER BY MAX(id) DESC
    """)

    rows = cursor.fetchall()

    sessions = []

    for session_id, first_message_id in rows:

        cursor.execute("""
        SELECT message
        FROM chats
        WHERE id=?
        """, (first_message_id,))

        title = cursor.fetchone()[0]

        if len(title) > 35:
            title = title[:35] + "..."

        sessions.append({
            "session_id": session_id,
            "title": title,
        })

    return sessions