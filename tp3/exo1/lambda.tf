# Lambda function
resource "aws_lambda_function" "EsgiAlM2LambdaBDosSantosPatatasTp3Exo1" {
  filename      = "app.zip"
  function_name = "EsgiAlM2BDosSantosPatatasTp3Exo1"
  role          = aws_iam_role.EsgiAlM2LambdaBDosSantosPatatasTp3Exo1.arn
  handler       = "app.handler"
  runtime       = "python3.13"


  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = "BDosSantosPatatas"
  }
}