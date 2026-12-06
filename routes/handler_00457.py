from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00457', methods=['GET'])
	def Handler00457_get():
		return Handler00457_post()

	@app.route('/api/xpathi-00/Handler00457', methods=['POST'])
	def Handler00457_post():
		RESPONSE = ""

		param = request.headers.get("Handler00457")
		if not param:
		    param = ""

		map94841 = {}
		map94841['keyA-94841'] = 'a-Value'
		map94841['keyB-94841'] = param
		map94841['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map94841['keyB-94841']
		bar = map94841['keyA-94841']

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

