import pytest

@pytest.fixture
def browser(request):
    print("open browser !!")
    
    env = request.config.getoption("--env")
    if env == "test":
        print("test env setup !!")
    elif env == "dev":
        print("dev env setup !!")
    elif env == "prod":
        print("prod env setup !!")
    else:
        print("invalid env value !!")
        pytest.exit("Invalid environment value. Please use 'test', 'dev', or 'prod'.")  

    yield env
    print("close browser !!")




def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="test", help="env value: test/dev/prod")  
