add_tool_numbers_tool = {
    'type': 'function',
    'function': {
        'name': 'add_two_numbers',
        'description': 'Add two numbers together',
        'parameters': {
            'type': 'object',
            'properties': {
                'a': {
                    'type': 'integer',
                    'description': 'The first number'
                },
                'b': {
                    'type': 'integer',
                    'description': 'The second number'
                }
            },
            'required': ['a', 'b']
        }
    }
}