import Pyro4


@Pyro4.expose
class Greeting:
    def say_hello(self, name):
        # Activity 1 Task: Return a welcome message
        return f"Welcome to Distributed Systems Laboratory! Hello, {name}."


def start_server():
    daemon = Pyro4.Daemon()  # Setup the daemon
    ns = Pyro4.locateNS()  # Locate the running name server

    # Register the greeting object with a nickname
    uri = daemon.register(Greeting)
    ns.register("example.greeting", uri)

    print("Server is ready...")
    daemon.requestLoop()  # Start the listening loop


if __name__ == "__main__":
    start_server()