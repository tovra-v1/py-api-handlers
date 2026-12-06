from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00543', methods=['GET'])
	def Handler00543_get():
		return Handler00543_post()

	@app.route('/api/xpathi-01/Handler00543', methods=['POST'])
	def Handler00543_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00543")
		
		if headers:
			param = headers[0]

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = "".join(['/Employees/Employee[@emplid=\'', bar, '\']'])

			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

