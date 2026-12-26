"""Hand-written meta descriptions for the pages with the most Search Console impressions. Applied when pages.py is imported.

Without these, build.py uses seo_desc or dek_en for English and desc_cut(dek_es) for Spanish, which can stop mid-sentence
and leave out the words people search for. Keep each one at 160 characters or fewer (checked below).
Posts are keyed by repo, guides by slug. "en" fills seo_desc, "es" fills seo_desc_es."""

POSTS_SEO = {
    "02-intune-compliance-report": {
        "en": "Intune compliance report with Microsoft Graph: PowerShell pulls the devices, Python turns them into a report for managers and an action list.",
        "es": "Informe de cumplimiento de Intune con Microsoft Graph: PowerShell saca los dispositivos y Python genera un informe para dirección y una lista de acciones.",
    },
    "05-it-ops-console": {
        "en": "Flask or PowerShell for an IT ops console? Both: a Flask and SQLite web app, PowerShell over CIM/WinRM for remote queries. Assets, warranties and shifts.",
        "es": "Consola de operaciones IT de sede en Flask y PowerShell: activos, garantías, checklists de salas, altas y bajas, turnos y salud de servicios en una app.",
    },
    "06-kubernetes-ingress-lab": {
        "en": "Cilium or Envoy for Kubernetes ingress? Both, on kind: Cilium eBPF with no kube-proxy, Envoy Gateway with Gateway API, cert-manager, external-dns, 9 e2e tests.",
    },
    "07-aws-private-connectivity": {
        "en": "AWS PrivateLink and private DNS in Terraform: SSM endpoints in five modules, tested without an AWS account through format, validation and security checks.",
        "es": "AWS PrivateLink y DNS privado en Terraform: endpoints de SSM en cinco módulos, probados sin cuenta de AWS con controles de formato, validación y seguridad.",
    },
    "09-gpu-node-remediation": {
        "en": "Kubernetes controller for GPU nodes: XID errors, ECC and temperature move each node through a state machine to drain, repair or quarantine it.",
        "es": "Controlador de Kubernetes para nodos GPU: los XID, el ECC y la temperatura llevan cada nodo por una máquina de estados para drenarlo, repararlo o aislarlo.",
    },
    "12-gpu-goodput-mtbi": {
        "en": "GPU goodput and MTBI simulator: a 1,024-GPU training job with failures, to see what checkpoints, spares and fast detection are worth.",
        "es": "Simulador de goodput y MTBI en GPU: un entrenamiento de 1.024 GPU con fallos para ver cuánto valen los checkpoints, los spares y la detección rápida.",
    },
    "19-ad-infra-health-check": {
        "es": "Chequeo de salud de Active Directory con PowerShell: controladores de dominio, replicación, DHCP, GPO y cuentas de administrador, por prioridad.",
    },
    "20-entra-sso-app-audit": {
        "en": "Entra ID SSO audit: SAML certificates and secrets about to expire, app owners, MFA coverage, risky permissions and SCIM across enterprise apps.",
        "es": "Auditoría SSO de Entra ID: certificados SAML y secretos a punto de caducar, propietarios, cobertura de MFA, permisos de riesgo y SCIM.",
    },
    "21-apple-fleet-audit": {
        "es": "Revisión semanal de Jamf Pro: certificado push y tokens, versiones, FileVault, SIP, bootstrap token, equipos sin conectar y discos llenos, dirección primero.",
    },
    "25-security-controls-evidence": {
        "es": "Registro de controles para ISO 27001, NIS2 y RGPD: evidencias que faltan, llegan tarde o fallan, excepciones caducadas y cómo de listo está cada marco.",
    },
    "38-it-asset-lifecycle-planner": {
        "es": "Revisión mensual de los equipos de IT con Device42 (salas de comunicaciones), Intune, Jamf y compras: inventario por serie, equipos de bajas y renovaciones.",
    },
    "40-change-calendar-risk-review": {
        "es": "Revisión semanal del CAB con ServiceNow, mapa de servicios, congelaciones e incidentes: qué cambios no están listos, cuáles coinciden y cómo fue el mes pasado.",
    },
    "22-dex-experience-score": {
        "en": "DEX score lab: a 0-10 experience score per laptop, site and department from endpoint telemetry, the cause behind each low score and the fixes that raise it.",
        "es": "Puntuación DEX: convierte la telemetría de los equipos en una nota de 0 a 10 por dispositivo, sede y departamento y ordena los arreglos que más la suben.",
    },
    "44-m365-copilot-readiness": {
        "es": "Preparación para Microsoft 365 Copilot por oleadas: licencias a recuperar, formación, MFA, SharePoint sobrecompartido, etiquetas, DLP y agentes sin dueño.",
    },
    "45-network-config-compliance": {
        "en": "Network configuration compliance report for Cisco, Aruba and FortiGate: backups, unsaved changes, telnet and SNMP, VLANs, firewall policies and end of support.",
        "es": "Informe de cumplimiento de la configuración de red en Cisco, Aruba y FortiGate: copias, cambios sin guardar, telnet y SNMP, VLAN, políticas y fin de soporte.",
    },
    "51-windows-server-baseline-drift": {
        "es": "Línea base de seguridad de Windows Server: revisión mensual por servidor, deriva, excepciones y una GPO sin vincular que explica 112 de 138 desvíos.",
    },
    "53-dns-dhcp-ipam-review": {
        "en": "DNS, DHCP and IPAM on Windows Server: monthly review of full scopes, failover, stale records, rogue DHCP, insecure zones and the IP plan.",
        "es": "DNS, DHCP e IPAM en Windows Server: revisión mensual de ámbitos llenos, conmutación, registros antiguos, DHCP no autorizado, zonas inseguras y plan IP.",
    },
    "73-citrix-vdi-session-health": {
        "en": "Weekly Citrix review: logon duration by phase, failed sessions, unregistered VDAs, machines left in maintenance, capacity at the peak and old clients.",
    },    "70-sql-server-maintenance-review": {
        "es": "Mantenimiento de base de datos SQL Server: revisión mensual de copias y log, pruebas de restauración, DBCC CHECKDB, jobs que fallan y sysadmin.",
    },
}

GUIDES_SEO = {
    "pms-hotelero-soporte-interfaces-y-cargo-a-habitacion-desde-el-tpv": {
        "es": "Check-in en el PMS de un hotel paso a paso: seis puntos donde se para, tarjetas, registro de viajeros y cargos a habitación rechazados desde el TPV.",
    },
    "hotel-en-pre-apertura-checklist-de-it-hasta-el-dia-de-apertura": {
        "es": "Checklist IT para la pre-apertura de un hotel: calendario desde la apertura, red por usos, circuitos, interfaces con el PMS, pruebas de check-in y soporte.",
    },
    "mecm-sccm-empaquetar-una-aplicacion-y-desplegarla": {
        "en": "MECM / SCCM application model step by step: silent install, detection method, content distribution, deployment and the client logs that tell the truth.",
        "es": "MECM / SCCM paso a paso: instalación silenciosa, método de detección, distribución de contenido, despliegue y los logs del cliente que dicen la verdad.",
    },
    "keycloak-sso-realm-clientes-oidc-y-saml-active-directory-por-ldap-mfa-e-invalid-redirect-uri": {
        "es": "Keycloak 26 para SSO interno: producción tras un proxy, realm, clientes OIDC y SAML, Active Directory por LDAP, roles, OTP e invalid_redirect_uri.",
    },
    "jamf-pro-enrolar-un-mac-y-desplegar-una-politica": {
        "en": "Jamf Pro step by step: automated or user-initiated Mac enrolment, inventory, a smart group and a policy that installs and configures, plus daily commands.",
        "es": "Jamf Pro paso a paso: enrolar un Mac (automatizado o por el usuario), inventario, un grupo inteligente y una política que instala y configura.",
    },
    "veeam-crear-un-job-comprobar-copias-y-restaurar": {
        "en": "Veeam Backup step by step: repository, backup job with retention, the warnings not to ignore, and restoring a file and a whole machine.",
        "es": "Veeam Backup paso a paso: repositorio, trabajo de copia con retención, los avisos que no hay que ignorar y la restauración de un fichero y de una máquina.",
    },
    "teams-rooms-poner-en-marcha-una-sala": {
        "en": "How to set up a Microsoft Teams Room: resource account, licence, device sign-in, peripherals, Pro Management Portal and typical Monday-morning failures.",
        "es": "Microsoft Teams Rooms: cuenta de recurso, licencia, inicio de sesión del dispositivo, periféricos, Pro Management Portal y los fallos típicos de una sala.",
    },
    "windows-11-perfil-temporal-o-danado-diagnostico-reparacion-y-datos-del-usuario": {
        "en": "Windows 11 temporary profile or \"User profile cannot be loaded\": read events 1511/1515, fix the ProfileList .bak key in regedit and keep the user's data.",
        "es": "Perfil temporal o dañado en Windows 11: eventos del servicio de perfiles, claves .bak de ProfileList, reparación segura, recuperar datos y copia de OneDrive.",
    },
    "gpo-plantillas-admx-almacen-central-edge-office-instalacion-de-msi-y-directivas-que-tardan-en-aplicarse": {
        "es": "Almacén central de ADMX en SYSVOL, plantillas de Edge y Microsoft 365 Apps, instalar un MSI por GPO y por qué una directiva tarda dos reinicios en aplicarse.",
    },
    "powershell-remoto-winrm-invoke-command-en-lote-segundo-salto-jea-y-acceso-denegado": {
        "en": "PowerShell remoting for IT ops: WinRM, Invoke-Command at scale with a throttle limit, the second hop, JEA, logging and fixing WinRM access denied.",
        "es": "PowerShell remoto con WinRM: puertos 5985 y 5986, Invoke-Command contra cientos de equipos, el segundo salto sin CredSSP, JEA, registro y un acceso denegado.",
    },
    "zabbix-windows-y-linux-a-fondo-servicios-eventlog-logs-procesos-userparameter-psk-y-un-elemento-no-soportado": {
        "es": "Zabbix agente 2 a fondo: servicios de Windows y systemd, eventlog[], log[] y logrt[], proc.num, UserParameter, cifrado PSK y un elemento not supported.",
    },
    "active-directory-directiva-de-contrasenas-pso-bloqueos-y-la-cuenta-que-se-bloquea-cada-manana": {
        "es": "Directiva de contraseñas y bloqueo en AD: PSO para administradores y cuentas de servicio, el evento 4740 y la cuenta que se bloquea sola cada mañana.",
    },
    "active-directory-comprobar-la-salud-dcdiag-repadmin-dns-sysvol-y-un-dc-que-no-replica": {
        "es": "Salud de Active Directory con dcdiag y repadmin: replicación, DNS, SYSVOL con DFSR, hora y FSMO, y los errores 8524, 1722, 8453 y 8606 cuando un DC no replica.",
    },
    "sharepoint-sitio-de-equipo-permisos-y-uso-compartido": {
        "en": "SharePoint Online team site with a Microsoft 365 group: the three permission levels, external sharing, versioning, the recycle bin and PowerShell.",
        "es": "SharePoint Online: sitio de equipo con grupo de Microsoft 365, tres niveles de permiso, uso compartido externo, versiones, papelera y PowerShell.",
    },
    "switches-hp-aruba-vlan-de-voz-lldp-med-trunk-lacp-enrutamiento-y-telefonos-en-la-vlan-de-datos": {
        "es": "VLAN de voz en switches Aruba con LLDP-MED: comandos para ArubaOS-Switch (2530, 2930F) y AOS-CX, y teléfonos que se quedan en la VLAN de datos.",
    },
    "fortigate-revision-de-reglas-contador-de-usos-reglas-sin-uso-any-any-reglas-tapadas-dueno-y-caducidad": {
        "es": "Revisión de políticas de FortiGate: Hit Count y Last Used, reglas sin uso y any-any, reglas tapadas, Policy Lookup, dueños y horarios que caducan.",
    },
    "windows-server-cuentas-de-servicio-gmsa-tareas-programadas-y-un-servicio-que-no-arranca": {
        "es": "Cuentas gMSA en Windows Server: clave raíz KDS, crear, instalar y probar una gMSA, usarla en servicios y tareas, y el error de inicio 7000/7038.",
    },
    "intune-error-0x87d1041c-la-aplicacion-no-se-detecto-despues-de-instalarse": {
        "es": "0x87D1041C en Intune: el instalador acabó bien, pero la regla de detección no encontró la aplicación. Siete causas, cómo probar la regla y cómo reintentar.",
    },
    "intune-error-0x80070643-y-0x8007ea61-traducir-el-codigo-al-del-instalador": {
        "es": "Los errores 0x8007 de Intune son el código del instalador en hexadecimal: 0x80070643 es 1603 y 0x8007EA61 es 60001. Tabla, comandos y registros.",
    },
    "dhcp-opcion-5-o-6-cual-entrega-el-dns-y-como-comprobarlo": {
        "es": "La opción 6 de DHCP entrega los DNS; la 5 es de un sistema anterior y no se usa. Cómo comprobarlas en Windows Server y arreglar un ámbito sin DNS.",
    },
    "gpresult-informe-html-que-gpo-se-aplican-y-por-que-una-se-deniega": {
        "es": "gpresult /h guarda el informe de GPO de un equipo y un usuario. Cómo sacarlo, leer las aplicadas y las denegadas, y resolver cada motivo de denegación.",
    },
    "journald-failed-to-write-entry-despite-vacuuming-disco-lleno-y-journal-danado": {
        "es": "journald avisa de Failed to write entry despite vacuuming: disco o inodos llenos, sistema en solo lectura o journal dañado. Cómo distinguirlo y arreglarlo.",
    },
    "windows-update-error-0x8007027f-no-hay-suficiente-energia-bateria-y-firmware": {
        "es": "0x8007027F es el error 639 de Windows: falta energía. Comprueba la carga, el cargador y la batería, y por qué el firmware falla aunque esté enchufado.",
    },
    "winrm-client-cannot-process-the-request-trustedhosts-https-y-kerberos": {
        "es": "El cliente WinRM no puede procesar la solicitud: qué arreglar según la segunda frase. Conectar por nombre, TrustedHosts con cuidado y HTTPS sin dominio.",
    },
    "esxi-this-host-currently-has-no-management-network-redundancy": {
        "es": "Aviso de ESXi: la red de gestión no tiene redundancia. Ver las vmnic, añadir la segunda, reconfigurar vSphere HA y cuándo tiene sentido ocultarlo.",
    },
    "sql-server-log-reuse-wait-desc-oldest-page-y-los-demas-motivos": {
        "es": "OLDEST_PAGE: una página modificada sin escribir en disco retiene el log. Cuándo es normal, qué mirar en checkpoints y disco, y los demás motivos.",
    },
    "mtpd-rto-y-rpo-diferencias-ejemplo-y-como-calcularlos": {
        "es": "MTPD: cuánto aguanta el negocio. RTO: en cuánto recuperar. RPO: cuántos datos se pierden. Ejemplo hora a hora y cómo comprobar que encajan.",
    },
}

KEYS = {"en": "seo_desc", "es": "seo_desc_es"}


def apply():
    from posts import POSTS
    from guides import GUIDES
    for items, field, table in ((POSTS, "repo", POSTS_SEO), (GUIDES, "slug", GUIDES_SEO)):
        by_key = {x[field]: x for x in items}
        for key, descs in table.items():
            assert key in by_key, f"seo_overrides: unknown {field} {key}"
            for lang, text in descs.items():
                assert len(text) <= 160, f"seo_overrides: {key} ({lang}) is {len(text)} characters"
                by_key[key][KEYS[lang]] = text
