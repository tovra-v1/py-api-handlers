from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00069', methods=['GET'])
	def Handler00069_get():
		response = make_response(render_template('web/redirect-00/Handler00069.html'))
		response.set_cookie('Handler00069', 'http%3A%2F%2Flocalhost%3A5000%2F',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00069_post()

	@app.route('/api/redirect-00/Handler00069', methods=['POST'])
	def Handler00069_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00069", "noCookieValueSupplied"))

		import configparser
		
		bar = 'safe!'
		conf74259 = configparser.ConfigParser()
		conf74259.add_section('section74259')
		conf74259.set('section74259', 'keyA-74259', 'a-Value')
		conf74259.set('section74259', 'keyB-74259', param)
		bar = conf74259.get('section74259', 'keyB-74259')

		import flask
		import urllib.parse

		try:
			url = urllib.parse.urlparse(bar)
			if url.netloc not in ['google.com'] or url.scheme != 'https':
				RESPONSE += (
					'Invalid URL.'
				)
				return RESPONSE
		except:
			RESPONSE += (
				'Error parsing URL.'
			)
			return RESPONSE

		return flask.redirect(bar)

		return RESPONSE

