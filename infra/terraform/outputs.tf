output "container_name" {
  description = "Name of the running container"
  value       = docker_container.web.name
}

output "container_id" {
  description = "ID of the running container"
  value       = docker_container.web.id
}

output "access_url" {
  description = "URL to open in the browser"
  value       = "http://localhost:${var.external_port}"
}