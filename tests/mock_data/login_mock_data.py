login_mock_data = [
    [
        "Authorization successful",
        {
            "email": "test1@gmail.com",
            "password": "1234567890"
        },
        200,
        "User is authorized successfully"
    ],
    [
        "Email not exist",
        {
            "email": "test2@gmail.com",
            "password": "1234567890"
        },
        401,
        "Invalid email or password"
    ],
    [
        "Wrong password",
        {
            "email": "test1@gmail.com",
            "password": "0987654321"
        },
        401,
        "Invalid email or password"
    ],
    [
        "Email is missing",
        {
            "password": "123456789"
        },
        400,
        "Field 'email' is required"
    ],
    [
        "Password is missing",
        {
            "email": "test@gmail.com"
        },
        400,
        "Field 'password' is required"
    ]
]