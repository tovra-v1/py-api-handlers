from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00925', methods=['GET'])
	def Handler00925_get():
		return Handler00925_post()

	@app.route('/api/xss-00/Handler00925', methods=['POST'])
	def Handler00925_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00925" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00925"}\'."
		param = query_string[paramLoc + len("Handler00925") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import configparser
		
		bar = 'safe!'
		conf82988 = configparser.ConfigParser()
		conf82988.add_section('section82988')
		conf82988.set('section82988', 'keyA-82988', 'a-Value')
		conf82988.set('section82988', 'keyB-82988', param)
		bar = conf82988.get('section82988', 'keyB-82988')


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

