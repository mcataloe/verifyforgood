#############################################
# S3 BUCKET FOR IRS DATA
#############################################

# Holds only data the IRS publishes, so S3's default encryption is enough.
# Use a customer managed key before storing any private data here.
#trivy:ignore:AWS-0132
resource "aws_s3_bucket" "irs_data" {
  bucket        = local.source_data_bucket_name
  force_destroy = var.environment != "prod"
}

resource "aws_s3_bucket_public_access_block" "irs_data" {
  bucket = aws_s3_bucket.irs_data.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "irs_data" {
  bucket = aws_s3_bucket.irs_data.id

  versioning_configuration {
    # Raw IRS ZIP/CSV history is preserved via object keys and manifests, not bucket versioning.
    status = "Suspended"
  }
}
