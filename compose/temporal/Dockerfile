# syntax=docker/dockerfile:1
ARG TEMPORAL_VERSION=1.31.5

FROM temporalio/admin-tools:${TEMPORAL_VERSION} AS admin-tools
FROM temporalio/server:${TEMPORAL_VERSION}

USER root
RUN apk add --no-cache postgresql17-client

COPY --from=admin-tools /usr/local/bin/temporal /usr/local/bin/
COPY --from=admin-tools /usr/local/bin/temporal-sql-tool /usr/local/bin/
COPY --from=admin-tools /etc/temporal/schema/postgresql/v12 /etc/temporal/schema/postgresql/v12
COPY --chmod=755 boot/*.sh /etc/temporal/boot/
COPY dynamicconfig.yaml /etc/temporal/config/dynamicconfig.yaml

USER temporal

ENTRYPOINT ["/etc/temporal/boot/init.sh"]
CMD ["/etc/temporal/entrypoint.sh"]
