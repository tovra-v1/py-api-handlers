from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00260', methods=['GET'])
	def Handler00260_get():
		return Handler00260_post()

	@app.route('/api/trustbound-00/Handler00260', methods=['POST'])
	def Handler00260_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00260")
		param = ""
		if values:
			param = values[0]

		superstring = f'39218{param}abcd'
		bar = superstring[len('39218'):len(superstring)-5]

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

