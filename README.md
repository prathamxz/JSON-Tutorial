# JSON-Tutorial

Javascript Object Notation


1. Lightweight Data format.
2. Easy to read and write for humans.
3. Language independend but based on javascript syntax.


# Where it is used 
API (REST, GRAPHQL)
Config files
Data storage
web apps , mobile apps

# Basic Structure
Data is in KEY - VALUE pair

Keys are alwaays in string
"name" : value

Values can be string int boolean array object null

# example of json 

        {
            "name" : "Pratham",
            "age" : 22,
            "isStudent" : false,
            "skills" : ["Java", "Python", "SQL", "ML"],
            "address" : {
                "street" : "20/3",
                "city" : "Pune",
                "Pincode" : 411000
            }



        }


## JSON Rules

    1. Keys must be in double quotes 
    2. String is in double quotes 
    3. Comments are not allowed
    4. No Trailing commas
    5. Data Types : String, Boolean, Array, Object, null.


{
    "languages" : ["java", "python", "c++"]
}

## Nested

{
    "users":  [
        {"name" : "A", "age": 25}
        {"name" : "B", "age": 23}
    ]
}



