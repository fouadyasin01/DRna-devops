## System Architecture

![Medicare Portal System Architecture](docs/architecture.jpeg)


## Kubernetes Network Security Architecture



```text
                Kubernetes NetworkPolicy Architecture
                           Medicare Portal

                        +----------------------+
                        |    Client / Internet |
                        +----------+-----------+
                                   |
                                   v
                        +----------------------+
                        |      Gateway Pod     |
                        |  (NGINX / Gateway)   |
                        +----------+-----------+
                                   | (3) allow-gateway-ingress
                                   v
====================================================================
=                      medicare Namespace                          =
=                                                                  =
=  (1) default-deny                                                =
=      Deny all ingress & egress traffic by default                =
=                                                                  =
=  (2) namespace-isolation                                         =
=      Allow traffic only between pods inside this namespace       =
=                                                                  =
=     +------------------------------------------------------+     =
=     |                 Application Services                 |     =
=     |------------------------------------------------------|     =
=     |  portal-service          |     messaging-service     |     =
=     +--------------------------+---------------------------+     =
=                                                                  =
=  (4a) allow-portal-to-mysql                                     =
=       portal-service → mysql-read, mysql-write                  =
=                                                                  =
=  (4b) allow-messaging-to-mysql-write                            =
=       messaging-service → mysql-write                           =
=                                                                  =
=     +------------------------------------------------------+     =
=     |                    MySQL Services                    |     =
=     |------------------------------------------------------|     =
=     | mysql-read                                           |     =
=     | mysql-write                                          |     =
=     +----------------------+-------------------------------+     =
=                            | (5) allow-mysql-replication         =
=                            v                                     =
=     +------------------------------------------------------+     =
=     |                  MySQL StatefulSet                   |     =
=     |------------------------------------------------------|     =
=     |   PRIMARY  --------> replication ------>  REPLICA    |     =
=     +------------------------------------------------------+     =
=                                                                  =
=  (6) restrict-egress                                             =
=      Application pods can only reach:                            =
=         • mysql-read                                             =
=         • mysql-write                                            =
=         • CoreDNS (DNS)                                          =
=                                                                  =
=      Blocked:                                                    =
=         ✖ Internet                                               =
=         ✖ Other namespaces                                       =
=                                                                  =
====================================================================
```
