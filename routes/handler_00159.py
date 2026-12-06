from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00159', methods=['GET'])
	def Handler00159_get():
		return Handler00159_post()

	@app.route('/api/codeinj-00/Handler00159', methods=['POST'])
	def Handler00159_post():
		RESPONSE = ""

		param = request.form.get("Handler00159")
		if not param:
			param = ""

		bar = ""
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[0]

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

