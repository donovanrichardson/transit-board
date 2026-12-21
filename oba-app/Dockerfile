FROM transit-board-oba_app_base

RUN grep -qF 'pattern="%h %l %u %t &quot;%r&quot; %s %b"' /usr/local/tomcat/conf/server.xml \
    || exit 1 && \
    sed -i 's|pattern="%h %l %u %t \&quot;%r\&quot; %s %b"|pattern="%h %l %u %t \&quot;%m %U %H\&quot; %s %b"|' \
        /usr/local/tomcat/conf/server.xml && \
    grep -qF 'pattern="%h %l %u %t &quot;%m %U %H&quot; %s %b"' /usr/local/tomcat/conf/server.xml \
    || exit 1

RUN wget -q -O /tmp/commons-collections-3.2.2.jar https://repo1.maven.org/maven2/commons-collections/commons-collections/3.2.2/commons-collections-3.2.2.jar && \
    echo "eeeae917917144a68a741d4c0dff66aa5c5c5fd85593ff217bced3fc8ca783b8  /tmp/commons-collections-3.2.2.jar" | sha256sum -c - && \
    for d in /usr/local/tomcat/webapps/ROOT/WEB-INF/lib /usr/local/tomcat/webapps/onebusaway-transit-data-federation-webapp/WEB-INF/lib; do \
        test -f $d/commons-collections-3.2.jar || exit 1; \
        rm $d/commons-collections-3.2.jar && cp /tmp/commons-collections-3.2.2.jar $d/ || exit 1; \
    done && \
    rm /tmp/commons-collections-3.2.2.jar

RUN wget -q -O /tmp/freemarker-2.3.35.jar https://repo1.maven.org/maven2/org/freemarker/freemarker/2.3.35/freemarker-2.3.35.jar && \
    echo "0fac87dddd78f1223139e8ef88e819c7f483c0a3835cdf5982ad5e4576d1d896  /tmp/freemarker-2.3.35.jar" | sha256sum -c - && \
    test -f /usr/local/tomcat/webapps/ROOT/WEB-INF/lib/freemarker-2.3.31.jar || exit 1 && \
    rm /usr/local/tomcat/webapps/ROOT/WEB-INF/lib/freemarker-2.3.31.jar && \
    mv /tmp/freemarker-2.3.35.jar /usr/local/tomcat/webapps/ROOT/WEB-INF/lib/

COPY bundle-watcher-lib.sh /usr/local/bin/bundle-watcher-lib.sh
COPY bundle-watcher.sh /usr/local/bin/bundle-watcher.sh
RUN chmod +x /usr/local/bin/bundle-watcher.sh

COPY bundle-watcher.ini /etc/supervisor/conf.d/bundle-watcher.conf
