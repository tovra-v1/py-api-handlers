from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00164', methods=['GET'])
	def Handler00164_get():
		return Handler00164_post()

	@app.route('/api/deserialization-00/Handler00164', methods=['POST'])
	def Handler00164_post():
		RESPONSE = ""

		param = request.form.get("Handler00164")
		if not param:
			param = ""

		string6880 = 'help'
		string6880 += param
		string6880 += 'snapes on a plane'
		bar = string6880[4:-17]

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

