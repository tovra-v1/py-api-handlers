from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00757', methods=['GET'])
	def Handler00757_get():
		return Handler00757_post()

	@app.route('/api/xpathi-01/Handler00757', methods=['POST'])
	def Handler00757_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00757")
		param = ""
		if values:
			param = values[0]

		map28279 = {}
		map28279['keyA-28279'] = 'a-Value'
		map28279['keyB-28279'] = param
		map28279['keyC'] = 'another-Value'
		bar = map28279['keyB-28279']

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			nodes = elementpath.select(root, f"/Employees/Employee[@emplid=\'{bar.replace('\'', '&apos;')}\']")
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

