TEST_CASES = [

    {
        "name": "Supported Claim",

        "context":
            "Python was created by Guido van Rossum in 1991.",

        "response":
            "Python was created by Guido van Rossum."
    },

    {
        "name": "Unsupported Claim",

        "context":
            "Python was created by Guido van Rossum.",

        "response":
            "Python is owned by Microsoft."
    },

    {
        "name": "Mixed Claims",

        "context":
            "Python was created by Guido van Rossum.",

        "response":
            (
                "Python was created by Guido van Rossum. "
                "Python is owned by Microsoft."
            )
    }
]