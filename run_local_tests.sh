#!/bin/bash
DEFAULT_URL="http://192.168.64.2:3001"
URL="${1:-$DEFAULT_URL}"
echo "Адрес: $URL"
IS_WORKING="no"
for i in $(seq 1 30); do	
	CODE=$(curl -s -o /dev/null -w "%{http_code}" "$URL/ping")
	if [ "$CODE" = "201" ]; then 
		echo "сервер отвечает"
		IS_WORKING="yes"
		break
	fi
	sleep 1
	done
if [ "$IS_WORKING" = "no" ]; then
	echo "сервер не отвечает"
	exit 1
fi
BASE_URL="$URL" pytest api_tests -v
RESULT=$?
if [ "$RESULT" = "0" ];then 
	echo "все тесты прошли"
else 
	echo "тесты упали"
fi
exit $RESULT


 
