from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00536', methods=['GET'])
	def Handler00536_get():
		return Handler00536_post()

	@app.route('/api/xpathi-01/Handler00536', methods=['POST'])
	def Handler00536_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00536")
		
		if headers:
			param = headers[0]

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			query = f"/Employees/Employee[@emplid=\'{bar}\']"
			nodes = elementpath.select(root, query)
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

