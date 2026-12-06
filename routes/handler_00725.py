from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00725', methods=['GET'])
	def Handler00725_get():
		return Handler00725_post()

	@app.route('/api/trustbound-00/Handler00725', methods=['POST'])
	def Handler00725_post():
		RESPONSE = ""

		param = request.args.get("Handler00725")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

