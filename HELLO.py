import time

def print_hello_every_second():
    """
    每秒打印一次HELLO
    """
    try:
        while True:
            print("HELLO")
            time.sleep(1)  # 暂停1秒
    except KeyboardInterrupt:
        print("\n程序已停止")

if __name__ == "__main__":
    print_hello_every_second()
