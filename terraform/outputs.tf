output "bucket_name" {
  value = aws_s3_bucket.data_lake.bucket
}

output "glue_database_name" {
  value = aws_glue_catalog_database.this.name
}

output "glue_role_arn" {
  value = aws_iam_role.glue_service_role.arn
}

output "redshift_load_role_arn" {
  value = var.enable_redshift_serverless ? aws_iam_role.redshift_load_role[0].arn : null
}

output "redshift_serverless_workgroup" {
  value = var.enable_redshift_serverless ? aws_redshiftserverless_workgroup.this[0].workgroup_name : null
}
