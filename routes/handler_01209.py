from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler01209', methods=['GET'])
	def Handler01209_get():
		return Handler01209_post()

	@app.route('/api/redirect-00/Handler01209', methods=['POST'])
	def Handler01209_post():
		RESPONSE = ""

		param = request.args.get("Handler01209")
		if not param:
			param = ""


		import flask
		import urllib.parse

		try:
			url = urllib.parse.urlparse(param)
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

		return flask.redirect(param)

		return RESPONSE


