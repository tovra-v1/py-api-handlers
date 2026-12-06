from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler01188', methods=['GET'])
	def Handler01188_get():
		return Handler01188_post()

	@app.route('/api/codeinj-00/Handler01188', methods=['POST'])
	def Handler01188_post():
		RESPONSE = ""

		values = request.form.getlist("Handler01188")
		param = ""
		if values:
			param = values[0]


		try:
			exec(param)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(param)}\''
			)

		return RESPONSE


