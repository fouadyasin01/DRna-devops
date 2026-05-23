{{- define "medicare-portal.name" -}}
medicare-portal
{{- end }}

{{- define "medicare-portal.fullname" -}}
{{ printf "%s-%s" .Chart.Name .Release.Name }}
{{- end }}