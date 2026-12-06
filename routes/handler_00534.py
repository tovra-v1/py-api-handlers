from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00534', methods=['GET'])
	def Handler00534_get():
		return Handler00534_post()

	@app.route('/api/xpathi-01/Handler00534', methods=['POST'])
	def Handler00534_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00534")
		
		if headers:
			param = headers[0]

		map58886 = {}
		map58886['keyA-58886'] = 'a-Value'
		map58886['keyB-58886'] = param
		map58886['keyC'] = 'another-Value'
		bar = map58886['keyB-58886']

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

