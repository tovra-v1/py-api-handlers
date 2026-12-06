from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00735', methods=['GET'])
	def Handler00735_get():
		return Handler00735_post()

	@app.route('/api/deserialization-00/Handler00735', methods=['POST'])
	def Handler00735_post():
		RESPONSE = ""

		param = request.args.get("Handler00735")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)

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

