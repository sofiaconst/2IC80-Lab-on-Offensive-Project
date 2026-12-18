#!/bin/sh
# Create the lab root CA and sign a server certificate with it.
# The CA private key stays in ca_dir. Only root.crt is copied to public_dir.
# Usage: generate-certificate.sh <name> <ip-address> <ca-dir> <public-dir>
set -eu

name=${1:?usage: generate-certificate.sh name ip-address}
ip_address=${2:?usage: generate-certificate.sh name ip-address}
ca_dir=${3:-/certs/ca}
public_dir=${4:-/lab-ca}
cert_dir="/certs/${name}"
root_key="$ca_dir/root.key"
root_cert="$ca_dir/root.crt"
server_key="$cert_dir/server.key"
server_csr="$cert_dir/server.csr"
server_cert="$cert_dir/server.crt"
extensions="$cert_dir/server.ext"

umask 077
mkdir -p "$ca_dir" "$public_dir" "$cert_dir"

if [ ! -s "$root_key" ] || [ ! -s "$root_cert" ]; then
    openssl req -x509 -newkey rsa:2048 -sha256 -days 3650 -nodes \
        -keyout "$root_key" -out "$root_cert" \
        -subj "/CN=SSL Lab Root CA" \
        -addext "basicConstraints=critical,CA:TRUE" \
        -addext "keyUsage=critical,keyCertSign,cRLSign"
fi

openssl req -new -newkey rsa:2048 -nodes \
    -keyout "$server_key" -out "$server_csr" \
    -subj "/CN=${name}"
printf 'basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature,keyEncipherment\nextendedKeyUsage=serverAuth\nsubjectAltName=DNS:%s,IP:%s\n' \
    "$name" "$ip_address" > "$extensions"

# Sign the server certificate request with the shared lab root CA.
openssl x509 -req \
    -in "$server_csr" \
    -CA "$root_cert" \
    -CAkey "$root_key" \
    -CAcreateserial \
    -out "$server_cert" \
    -days 200 \
    -sha256 \
    -extfile "$extensions"

cp "$root_cert" "$public_dir/root.crt"
chmod 644 "$public_dir/root.crt"
rm -f "$server_csr" "$extensions"
echo "Server certificate created in $cert_dir; public CA certificate is in $public_dir"
