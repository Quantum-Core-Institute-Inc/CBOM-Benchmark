resource "aws_lb_listener" "local_policy" {
  load_balancer_arn = var.lb_arn
  port = 9443
  protocol = "HTTPS"
  ssl_policy = local.edge_tls_policy
  certificate_arn = var.cert_arn
  default_action {
    type = "fixed-response"
    fixed_response {
      content_type = "text/plain"
      status_code = "200"
    }
  }
}
