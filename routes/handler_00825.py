from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00825', methods=['GET'])
	def Handler00825_get():
		return Handler00825_post()

	@app.route('/api/deserialization-00/Handler00825', methods=['POST'])
	def Handler00825_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00825")
		param = ""
		if values:
			param = values[0]

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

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

