
import sys, yaml, test_emitter

def test_loader_error(error_filename, verbose=False):
    try:
        with open(error_filename, 'rb') as file:
            list(yaml.load_all(file, yaml.FullLoader))
    except yaml.YAMLError as exc:
        if verbose:
            print("%s:" % exc.__class__.__name__, exc)
    else:
        raise AssertionError("expected an exception")

test_loader_error.unittest = ['.loader-error']

def test_loader_error_string(error_filename, verbose=False):
    try:
        with open(error_filename, 'rb') as file:
            list(yaml.load_all(file.read(), yaml.FullLoader))
    except yaml.YAMLError as exc:
        if verbose:
            print("%s:" % exc.__class__.__name__, exc)
    else:
        raise AssertionError("expected an exception")

test_loader_error_string.unittest = ['.loader-error']

def test_loader_error_single(error_filename, verbose=False):
    try:
        with open(error_filename, 'rb') as file:
            yaml.load(file.read(), yaml.FullLoader)
    except yaml.YAMLError as exc:
        if verbose:
            print("%s:" % exc.__class__.__name__, exc)
    else:
        raise AssertionError("expected an exception")

test_loader_error_single.unittest = ['.single-loader-error']

def test_emitter_error(error_filename, verbose=False):
    with open(error_filename, 'rb') as file:
        events = list(yaml.load(file, Loader=test_emitter.EventsLoader))
    try:
        yaml.emit(events)
    except yaml.YAMLError as exc:
        if verbose:
            print("%s:" % exc.__class__.__name__, exc)
    else:
        raise AssertionError("expected an exception")

test_emitter_error.unittest = ['.emitter-error']

def test_dumper_error(error_filename, verbose=False):
    with open(error_filename, 'rb') as file:
        code = file.read()
    try:
        import yaml
        from io import StringIO
        exec(code)
    except yaml.YAMLError as exc:
        if verbose:
            print("%s:" % exc.__class__.__name__, exc)
    else:
        raise AssertionError("expected an exception")

test_dumper_error.unittest = ['.dumper-error']

def test_safe_load_errors(verbose=False):
    cases = [
        ("d: 1979-05-27T07:32:60Z", yaml.constructor.ConstructorError),
        ("d: 1979-13-27", yaml.constructor.ConstructorError),
        ("d: 1979-05-00", yaml.constructor.ConstructorError),
        ("d: 0000-01-01", yaml.constructor.ConstructorError),
        ("d: 1979-05-27T07:32:00+99:00", yaml.constructor.ConstructorError),
        ("!!int ''", yaml.constructor.ConstructorError),
        ("!!int '+'", yaml.constructor.ConstructorError),
        ("!!float ''", yaml.constructor.ConstructorError),
        ("!!float '+'", yaml.constructor.ConstructorError),
        ("!!bool 'yes please'", yaml.constructor.ConstructorError),
        ("!!timestamp ''", yaml.constructor.ConstructorError),
        ('"\\UFFFFFFFF"', yaml.scanner.ScannerError),
        ('"\\U00110000"', yaml.scanner.ScannerError),
    ]
    if hasattr(sys, 'get_int_max_str_digits'):
        cases.append(("num: " + "1" * (sys.get_int_max_str_digits() + 1),
                      yaml.constructor.ConstructorError))
    for doc, expected_exc in cases:
        try:
            yaml.safe_load(doc)
        except expected_exc as exc:
            assert isinstance(exc, yaml.YAMLError)
            if verbose:
                print("%s:" % exc.__class__.__name__, exc)
        else:
            raise AssertionError("expected %s for %r" % (expected_exc.__name__, doc))

test_safe_load_errors.unittest = True

if __name__ == '__main__':
    import test_appliance
    test_appliance.run(globals())

