from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00819', methods=['GET'])
	def Handler00819_get():
		return Handler00819_post()

	@app.route('/api/codeinj-00/Handler00819', methods=['POST'])
	def Handler00819_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00819")
		param = ""
		if values:
			param = values[0]

		bar = param

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

