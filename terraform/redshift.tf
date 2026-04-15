resource "aws_redshiftserverless_namespace" "this" {
  count = var.enable_redshift_serverless ? 1 : 0

  namespace_name      = replace(local.name_prefix, "-", "_")
  db_name             = "analytics"
  admin_username      = var.redshift_admin_username
  admin_user_password = var.redshift_admin_password
  iam_roles           = [aws_iam_role.redshift_load_role[0].arn]
}

resource "aws_redshiftserverless_workgroup" "this" {
  count = var.enable_redshift_serverless ? 1 : 0

  namespace_name = aws_redshiftserverless_namespace.this[0].namespace_name
  workgroup_name = replace(local.name_prefix, "-", "_")
  base_capacity  = 8
  publicly_accessible = false
}
