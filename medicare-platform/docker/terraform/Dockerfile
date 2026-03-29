FROM hashicorp/terraform:1.14.8

WORKDIR /workspace

ARG UID
ARG GID

# Validate build arguments
RUN test -n "$UID" && test -n "$GID"

# Create non-root user matching host
RUN addgroup -g ${GID} terraform && \
    adduser -D -u ${UID} -G terraform terraform

# Fix permissions
RUN chown -R terraform:terraform /workspace

USER terraform

ENTRYPOINT ["terraform"]
CMD ["--help"]