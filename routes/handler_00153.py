from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00153', methods=['GET'])
	def Handler00153_get():
		return Handler00153_post()

	@app.route('/api/trustbound-00/Handler00153', methods=['POST'])
	def Handler00153_post():
		RESPONSE = ""

		param = request.form.get("Handler00153")
		if not param:
			param = ""

		bar = param + '_SafeStuff'

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

