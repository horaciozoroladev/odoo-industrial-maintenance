ARG ODOO_VERSION=19.0

FROM odoo:${ODOO_VERSION}

USER root

COPY --chown=odoo:odoo addons/ /mnt/extra-addons/

USER odoo