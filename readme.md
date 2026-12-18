# Serverless Visitor Counter on AWS Lambda + DynamoDB

A serverless API that counts how many times each name has visited.
Calling `?name=Rafi` three times returns visit #3.

## Architecture
Browser → Lambda Function URL → Lambda (Python) → DynamoDB table → count returned

## AWS Services Used
- **Lambda**: runs the Python code only when called, with no server to manage
- **DynamoDB**: stores one row per name (partition key: `name`)
- **IAM**: a dedicated execution role with least-privilege access
- **CloudWatch Logs**: for debugging

## How It Works
1. The browser calls the Function URL with `?name=Rafi`
2. Lambda reads `name` from the query string
3. Lambda adds 1 to `visits` for that name in DynamoDB
4. Lambda returns `{"message": "Hello Rafi, you are visit #3"}`

## Security
- The execution role allows only `dynamodb:UpdateItem` and `dynamodb:GetItem` on the `visitors` table (see `policy.json`)
- I replaced the broad `PowerUserRole` with a small role (least privilege)
- The Function URL uses Auth type NONE for learning, so it is not published here

## Problems I Fixed
- **`//name=rafi` instead of `/?name=rafi`**: the `?` starts the query string. Without it, the code used the default "stranger".
- **Wrong role attached**: the function was using `PowerUserRole`, so I created a new role with only logging and one DynamoDB table.
- **"Table already exists" error**: the table had already been created, so I reused it.

## What I Learned
- Lambda forgets everything between runs, so data must live in a database
- An IAM role is like a badge: it decides which services the function can use
- Least privilege: give only the actions and resources needed
- Logs in CloudWatch are how you debug serverless code

## Next Steps
Host a web page on S3 that calls this API (full-stack app).