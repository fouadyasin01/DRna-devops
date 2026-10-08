{{- define "medicare-messaging.name" -}}
medicare-messaging
{{- end }}

{{- define "medicare-messaging.fullname" -}}
{{ printf "%s-%s" .Chart.Name .Release.Name }}
{{- end }}