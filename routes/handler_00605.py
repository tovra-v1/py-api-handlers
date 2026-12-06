from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00605', methods=['GET'])
	def Handler00605_get():
		return Handler00605_post()

	@app.route('/api/deserialization-00/Handler00605', methods=['POST'])
	def Handler00605_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00605")
		
		if headers:
			param = headers[0]

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import pickle
		import base64
		import helpers.utils

		helpers.utils.sharedstr = "no pickles to be seen here"

		try:
			unpickled = pickle.loads(base64.urlsafe_b64decode(bar))
		except:
			RESPONSE += (
				'Unpickling failed!'
			)
			return RESPONSE

		RESPONSE += (
			f'shared string is {helpers.utils.sharedstr}'
		)

		return RESPONSE

