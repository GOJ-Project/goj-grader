from app import App


def main():
    app = App()

    app.run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Exiting Grader")
        exit(0)
