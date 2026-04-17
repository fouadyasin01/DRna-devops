{{- define "medicare-messaging.name" -}}
medicare-messaging
{{- end }}

{{- define "medicare-messaging.fullname" -}}
{{ printf "%s-%s" .Release.Name .Chart.Name }}
{{- end }}
