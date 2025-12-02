def pipe_child(conn):
    conn.send("Hello from child via pipe!")
    conn.close()
