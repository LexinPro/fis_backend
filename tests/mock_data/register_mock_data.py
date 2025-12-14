register_mock_data = [
    [
        "Успешная регистрация",
        {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": "test"
        },
        201,
        "User is registered successfully"
    ],
    [
        "Повторяющиеся email",
        {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": "test"
        },
        400,
        "User with email 'test1@gmail.com' already exists"
    ],
    [
        "Невалидный email",
        {
            "email": "test1",
            "password": "1234567890",
            "username": "test"
        },
        400,
        "Email 'test1' has invalid format"
    ],
    [
        "Email не строка",
        {
            "email": 12,
            "password": "1234567890",
            "username": "test"
        },
        400,
        "Field 'email' must be a string"
    ],
    [
        "Email пустая строка",
        {
            "email": "",
            "password": "1234567890",
            "username": "test"
        },
        400,
        "Email '' has invalid format"
    ],
    [
        "Email пропущен",
        {
            "password": "1234567890",
            "username": "test"
        },
        400,
        "Field 'email' is required"
    ],
    [
        "Пароль из разных алфавитов",
        {
            "email": "test1@gmail.com",
            "password": "信任科学123!мууамveve",
            "username": "test"
        },
        201,
        "User is registered successfully"
    ],
    [
        "Длина пароля меньше 8 символов",
        {
            "email": "test1@gmail.com",
            "password": "123",
            "username": "test"
        },
        400,
        "Field 'password' must be at least 8 characters"
    ],
    [
        "Длина пароля больше 64 символов",
        {
            "email": "test1@gmail.com",
            "password": "123епмршгкуаиещкца0прп43хйукшмпйкмщхуп0шз3кйумп05ш4зктйума0ше4пхйузмл5п031шкмйу0пш3озкйэьмпйкшзщмуьп5шо3зкэйьум",
            "username": "test"
        },
        400,
        "Field 'password' must be at most 64 characters"
    ],
    [
        "Поле 'Пароль' пропущен",
        {
            "email": "test1@gmail.com",
            "username": "test"
        },
        400,
        "Field 'password' is required"
    ],
    [
        "Пароль не строка",
        {
            "email": "test1@gmail.com",
            "password": 1234567890,
            "username": "test"
        },
        400,
        "Field 'password' must be a string"
    ],
    [
        "Имя из разных алфавитов",
        {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": "信任科学123!мууамveve"
        },
        201,
        "User is registered successfully"
    ],
    [
        "Имя не строка",
        {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": 123
        },
        400,
        "Field 'username' must be a string"
    ],
    [
        "Имя меньше 1 символа",
        {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": ""
        },
        400,
        "Field 'username' must be at least 1 characters"
    ],
    [
        "Имя больше 32 символов",
        {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": "bormvfk'vfpgpkmd fmvfpmv]vrvfvf34-ve-rvfpvfvr-3ervmkfpqvgrp4e'qv;f3rkefpvald"
        },
        400,
        "Field 'username' must be at most 32 characters"
    ],
    [
        "Имя пропущено",
        {
            "email": "test1@gmail.com",
            "password": "1234567890"
        },
        400,
        "Field 'username' is required"
    ],
]
