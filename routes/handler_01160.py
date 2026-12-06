from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler01160', methods=['GET'])
	def Handler01160_get():
		return Handler01160_post()

	@app.route('/api/redirect-00/Handler01160', methods=['POST'])
	def Handler01160_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01160")

		import configparser
		
		bar = 'safe!'
		conf27771 = configparser.ConfigParser()
		conf27771.add_section('section27771')
		conf27771.set('section27771', 'keyA-27771', 'a_Value')
		conf27771.set('section27771', 'keyB-27771', param)
		bar = conf27771.get('section27771', 'keyA-27771')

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

