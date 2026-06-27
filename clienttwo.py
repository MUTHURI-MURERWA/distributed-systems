import Pyro4


def run_client():
    # Connect to the server using the text URI nickname
    uri = "PYRONAME:example.greeting"
    greeting = Pyro4.Proxy(uri)

    # Call the remote method and pass "Alice" as the parameter
    response = greeting.say_hello("Alice")
    print(response)


if __name__ == "__main__":
    run_client()