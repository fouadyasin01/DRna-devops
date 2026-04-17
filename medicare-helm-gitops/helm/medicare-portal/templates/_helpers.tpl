{{- define "medicare-portal.name" -}}
medicare-portal
{{- end }}

{{- define "medicare-portal.fullname" -}}
{{ printf "%s-%s" .Release.Name .Chart.Name }}
{{- end }}
