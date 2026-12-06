resource "aws_lb_listener" "omitted" {
  load_balancer_arn = var.lb_arn
  port = 11443
  protocol = "HTTPS"
  certificate_arn = var.cert_arn
  default_action {
    type = "fixed-response"
    fixed_response {
      content_type = "text/plain"
      status_code = "200"
    }
  }
}
