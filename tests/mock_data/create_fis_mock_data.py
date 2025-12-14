create_fis_mock_data = [
    [
        "Create configuration FIS is successful",
        {
            "name": "Test_configuration",
            "second_name": "Тестовая конфигурация"
        },
        201,
        "Configuration FIS is created"
    ],
    [
        "Name is missing",
        {
            "second_name": "Тестовая конфигурация"
        },
        400,
        "Field 'name' is required"
    ],
    [
        "Second name is missing",
        {
            "name": "Test_configuration"
        },
        201,
        "Configuration FIS is created"
    ],
    [
        "Name is not string",
        {
            "name": 123,
            "second_name": "Тестовая конфигурация"
        },
        400,
        "Field 'name' must be a string"
    ],
    [
        "Second name is not string",
        {
            "name": "Test_configuration",
            "second_name": 123
        },
        400,
        "Field 'second_name' must be a string"
    ],
    [
        "Name is incorrect (space)",
        {
            "name": "Test configuration",
            "second_name": "Тестовая конфигурация"
        },
        400,
        "Field 'name' must contain only english letters, numbers and underscopes"
    ],
    [
        "Name is incorrect (2)",
        {
            "name": "Тестовая_конфигурация",
            "second_name": "Тестовая конфигурация"
        },
        400,
        "Field 'name' must contain only english letters, numbers and underscopes"
    ]
]